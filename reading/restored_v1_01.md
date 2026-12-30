# Old lessons, mended, page 1 of 2

### 1

> **They ask:** How do I make monuments bring player 1 more gold?

**Vitruvius:** By raising one of that player's resources with `xsEffectAmount`.

```xs
void richerMonuments() {
    xsEffectAmount(cModResource, cAttributeMonumentGoldTrickle, cAttributeAdd, 0.5, 1);
}
```

The five values are: the kind of effect, the resource, add or set, the amount, and the player. There are sister resources for food, wood and stone. I have no source for how much gold 0.5 yields in a minute, so measure it in a test game before you promise anyone riches.

---

### 2

> **They ask:** In XS, how do I greet anyone who is playing the Poles or the Bohemians?

**Vitruvius:** Walk along the row of players and ask each one's civilization. A courteous host checks who has come before speaking.

```xs
void greetTheNorth() {
    int p = 1;
    while (p <= 8) {
        if (xsGetPlayerInGame(p)) {
            int civ = xsGetPlayerCivilization(p);
            if (civ == cPoles || civ == cBohemians) {
                xsChatData("The northern lords have arrived: player %d", p);
            }
        }
        p = p + 1;
    }
}
```

Call `greetTheNorth()` once, from `main()` or from a trigger.

---

### 3

> **They ask:** My AI rule has `(can-train villager)` as its test and `(villager)` as its action. Nothing is trained. Why?

**Vitruvius:** You have named the man but given him no order. After the arrow, every line must be a command.

```per
(defrule
	(can-train villager)
=>
	(train villager)
)
```

`can-train` already checks the cost, so a separate test for food is not needed.

---

### 4

> **They ask:** I want a one-against-one map where neither player can blame the gold. How close can a random map come?

**Vitruvius:** Very close in distance, though not a perfect mirror. Give both players the same objects on the same ring:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  set_circular_placement
  min_distance_to_players 12
  max_distance_to_players 12
}
```

`set_circular_placement` measures a true circle; without it the distance is a square, and gold in a corner lies farther away. The direction is still left to chance: one player may find gold behind the town, the other in front. If you want every stone mirrored, place each piece at a fixed `land_position`.

---

### 5

> **They ask:** Write an XS rule that announces, once, when player 1 reaches the Castle Age.

**Vitruvius:** Let a sentry look every few seconds, then go off duty when the news is delivered.

```xs
rule castleAgeWatch
    active
    minInterval 5
    maxInterval 5
{
    if (xsPlayerAttribute(1, cAttributeCurrentAge) >= cCastleAge) {
        xsChatData("Player %d has reached the Castle Age.", 1);
        xsDisableSelf();
    }
}
```

The function is `xsPlayerAttribute`. There is no `xsGetPlayerAttribute`, natural as the name sounds.

---

### 6

> **They ask:** My forests look right on a small map, but on the largest they become a few enormous blots. Why?

**Vitruvius:** `land_percent` already grows with the map, but `number_of_clumps` does not. The same twenty clumps must share far more forest, so each becomes a monster. Let the number of clumps grow too:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 10
  number_of_clumps 12
  set_scale_by_groups
  set_avoid_player_start_areas
}
```

The number you write is for a map of 100 by 100 tiles, so choose it a little lower than before.

---

### 7

> **They ask:** What does `behavior_version 1` really do? I was told it makes the villagers smarter.

**Vitruvius:** A charming rumour, but false. It has nothing to do with villagers. It changes how land is measured: `number_of_tiles` and `land_percent` then *include* the square set by `base_size`, instead of adding to it. It also mends a fault in which the order of lands influenced the result.

So lands come out smaller when you add it to an old map. To keep the old size, raise `number_of_tiles` by (2 × base_size + 1)². For a `base_size` of 5 that is 121 tiles.

---

### 8

> **They ask:** Make Loom take only 10 seconds to research for player 1, using XS.

**Vitruvius:** Technology 22 is Loom, and `cModifyTech` is the effect that alters a technology.

```xs
void quickLoom() {
    xsEffectAmount(cModifyTech, 22, cAttrSetTime, 10, 1);
}
```

This *sets* the time to ten seconds. It does not subtract ten or halve it.

---

### 9

> **They ask:** The game rejects this AI rule. What is wrong?
> (defrule train-villager
> (can-train villager)
> =>
> (train villager)

**Vitruvius:** Two faults, and the second hides behind the first. The final bracket is missing, and the rule has a name. AI rules have no names: after `defrule` the tests begin at once.

```per
; train a villager whenever we can
(defrule
	(can-train villager)
=>
	(train villager)
)
```

If you want a label, write it as a comment after a semicolon. *Nomen non est omen* here: the game does not want the name at all.

---

### 10

> **They ask:** Why does this AI rule fail?
> (defrule
> (can-build house)
> (build house))

**Vitruvius:** Nothing separates the question from the command. The arrow `=>` does that work, like the threshold between forecourt and house.

```per
(defrule
	(can-build house)
=>
	(build house)
)
```

---

### 11

> **They ask:** Can a `defconst` in an AI file hold text, or only numbers?

**Vitruvius:** It can hold text. The reference on AI limits says a constant may be a whole number from -32768 to 32767, or a string in quotation marks. UserPatch brought text constants in 2012.

```per
(defconst greeting "Ave! Your walls look tired.")

(defrule
	(true)
=>
	(chat-to-all greeting)
	(disable-self)
)
```

Behind the curtain the constant holds the number of a line in a table of texts, so do not compare two texts with it. I have not run this example in Definitive Edition.

---

### 12

> **They ask:** My XS file says `extern const int cAttributeFood = 0` and will not load. What should I change?

**Vitruvius:** The line lacks its closing semicolon, but the better cure is to remove it. `cAttributeFood` belongs to the game and is always there; you need not declare it, and should not declare it twice.

Declare only constants of your own, and close each with a semicolon:

```xs
const int PRIZE = 100;     // our own constant

void givePrize() {
    xsSetPlayerAttribute(1, cAttributeFood, xsPlayerAttribute(1, cAttributeFood) + PRIZE);
}
```

Add `extern` only if another XS file must see the constant.

---

### 13

> **They ask:** Why do so many map scripts use the number 9320?

**Vitruvius:** It is not a magic word, only the largest safe number. When you scale by map size, the game multiplies your count. Above 9320 that multiplication fails on Ludicrous, the largest map.

So scripters write 9320 when they mean "as many as will fit":

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<TERRAIN_GENERATION>
create_terrain DIRT3 {
  base_terrain GRASS
  land_percent 5
  number_of_clumps 9320
  set_scale_by_groups
}
```

If nothing is scaled, a larger number does no harm. And if the layer is only a little decoration, a small number makes the map load sooner.

---

### 14

> **They ask:** How do I make the sea grow deeper gradually, away from the coast?

**Vitruvius:** Lay the shades one inside another. Each new terrain keeps two tiles from every other kind, so it cannot reach the edge of the one around it.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 30
}
<TERRAIN_GENERATION>
create_terrain MED_WATER {
  base_terrain WATER
  land_percent 100
  number_of_clumps 1
  spacing_to_other_terrain_types 2
}
create_terrain DEEP_WATER {
  base_terrain MED_WATER
  land_percent 100
  number_of_clumps 1
  spacing_to_other_terrain_types 2
}
```

The order matters. A terrain keeps its distance only from what already exists when it is made.

---

### 15

> **They ask:** Trees keep growing at the very edge of the sea, and nobody can build a dock. How do I clear the shore?

**Vitruvius:** Ask the forest to keep its distance from other terrains, water among them.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 60
}
<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 12
  number_of_clumps 12
  spacing_to_other_terrain_types 5
}
```

The forest avoids only terrain already on the map. If you add ponds or beaches *after* it, give them a spacing of their own.

---

### 16

> **They ask:** Some of my gold lies jammed against the cliffs, where villagers cannot reach it. Can I prevent that?

**Vitruvius:** Yes, with one line: `avoid_cliff_zone`. The map guide advises at least 2, since cliffs are broad and a distance of 1 leaves no real gap.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<CLIFF_GENERATION>
min_number_of_cliffs 4
max_number_of_cliffs 7
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 5
  number_of_groups 6
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 25
  avoid_cliff_zone 3
  avoid_forest_zone 2
}
```

`avoid_forest_zone` is a different guard. It keeps the gold from trees, and does nothing about cliffs or slopes.

---

### 17

> **They ask:** Can I make a forest that looks dense but lets soldiers walk through, by setting its spacing to 0?

**Vitruvius:** No. `spacing_to_other_terrain_types` only decides how near a forest may come to other terrains, and 0 is already the default. The trees themselves block the way.

What you can do is paint a forest floor with `terrain_mask 1`, which takes its looks from the new terrain but its behaviour from the grass below, and then scatter single trees upon it:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 15
  number_of_clumps 10
  terrain_mask 1
}
<OBJECTS_GENERATION>
create_object OAKTREE {
  number_of_objects 150
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 12
}
```

Soldiers pass between the trees, not through them. It is an open wood rather than a ghostly one. I have not seen it in the game, so look before you publish.

---

### 18

> **They ask:** In my map script I gave walls more hitpoints with GAIA_SET_ATTRIBUTE, yet the players' walls are unchanged.

**Vitruvius:** You strengthened only the walls that belong to nobody. `GAIA_SET_ATTRIBUTE` is for Gaia; `SET_ATTRIBUTE` is for the players.

```rms
<PLAYER_SETUP>
random_placement
effect_amount SET_ATTRIBUTE WALL ATTR_HITPOINTS 3240
```

Our game data gives a new Stone Wall 1,080, so this makes every wall as strong as three. Stay well below 32,767 even after upgrades: beyond that an object is destroyed the moment it appears. The Fortified Wall is another object and needs a line of its own.

---

### 19

> **They ask:** How do I make my AI's villagers fight back while the town is attacked, and go back to work afterwards?

**Vitruvius:** Raise `sn-allow-civilian-defense` to 3 while there is danger, and return it to its usual 1 when there is none. At 3, villagers defend against all weak units except warships.

```per
(defrule
	(town-under-attack)
=>
	(set-strategic-number sn-allow-civilian-defense 3)
)

(defrule
	(not (town-under-attack))
=>
	(set-strategic-number sn-allow-civilian-defense 1)
)
```

The second rule is the one people forget. Without it, a single raid turns farmers into soldiers for the rest of the game.

---

### 20

> **They ask:** How do I open a few clearings inside large forests?

**Vitruvius:** Paint the forest first, then paint grass over parts of it. The base terrain of the second layer is the forest itself.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 20
  number_of_clumps 8
}
create_terrain GRASS {
  base_terrain FOREST
  land_percent 1
  number_of_clumps 5
}
```

---

### 21

> **They ask:** Do I have to write `terrain_type` and `base_terrain` every time? I was told the game refuses to load without them.

**Vitruvius:** It does not refuse. Leave them out and both quietly become GRASS. That is the danger: on a desert map, a `create_terrain` without `base_terrain` looks for grass, finds none, and does nothing.

So write them always, not because the law demands it, but because the default may not be what you meant:

```rms
<LAND_GENERATION>
base_terrain DESERT
create_player_lands {
  terrain_type DESERT
  land_percent 40
}
<TERRAIN_GENERATION>
create_terrain PALM_DESERT {
  base_terrain DESERT
  land_percent 10
  number_of_clumps 12
}
```

---

### 22

> **They ask:** If I forget `number_of_objects`, does the game place nothing?

**Vitruvius:** It places one. The default is 1, so a forgotten line gives each player a single lonely lump of gold. For a proper mine, say how many and keep them together:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
}
```

If truly nothing appears, suspect the distances: when the minimum is greater than the maximum, no object is placed.

---

### 23

> **They ask:** Can a map script make units march faster on roads?

**Vitruvius:** Not on roads alone; I know of no map command that ties speed to the ground. A map script can change a unit's speed everywhere:

```rms
<PLAYER_SETUP>
random_placement
effect_percent MUL_ATTRIBUTE VILLAGER_CLASS ATTR_MOVE_SPEED 115
```

With `effect_percent` the amount is in hundredths, so 115 means 1.15 times the usual speed. For a true Appian Way you would need XS that watches where each unit stands, which is a larger work.

---

### 24

> **They ask:** I used `set_zone_by_team`, but allies still start far apart. What did I miss?

**Vitruvius:** That command does not move anybody. It only lets the lands of allies touch, while other zones keep their distance. To seat allies side by side, use `grouped_by_team`:

```rms
<PLAYER_SETUP>
grouped_by_team
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 40
  base_size 9
  set_zone_by_team
  other_zone_avoidance_distance 10
}
```

Here the two work as partners: the first brings friends near, the second lets their shores join. "Team Together" must also be ticked in the lobby, as it is by default.

---

### 25

> **They ask:** My AI file says `(defconst VILLAGER-ID)` and fails. What belongs there?

**Vitruvius:** A value. Every constant needs a name and a value, and for a villager the number is 83.

```per
(defconst villager-id 83)

(defrule
	(can-train villager-id)
=>
	(train villager-id)
)
```

Beware of old lists that say 129. In Definitive Edition that is a Mill. For most rules you need no number at all, since the AI language already knows the word `villager`.

---

### 26

> **They ask:** My XS uses `while (gold is below 100) { }` to wait for player 1 to become rich, and the game freezes. How should I wait?

**Vitruvius:** A `while` loop does not wait; it stands in the doorway and nobody can pass. The game must finish your loop before time moves on, and the gold cannot change until it does.

Use a rule, which looks, leaves, and returns:

```xs
rule treasuryWatch
    active
    minInterval 2
    maxInterval 2
{
    if (xsPlayerAttribute(1, cAttributeGold) >= 100) {
        xsChatData("The treasury of player %d is ready.", 1);
        xsDisableSelf();
    }
}
```

---

### 27

> **They ask:** How do I start each player with ten soldiers standing in a tight block?

**Vitruvius:** Ask for a tight group, and give it a ring to stand in, clear of the Town Center.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object MILITIA {
  number_of_objects 10
  set_tight_grouping
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 14
}
```

Leave out `set_gaia_object_only`, or the men will belong to nobody. For Roman Legionaries, add `#const LEGIONARY 1793` at the top and use that name.

---

### 28

> **They ask:** How do I get natural coasts instead of square ones? Someone told me to raise `border_fuzziness`.

**Vitruvius:** Then that adviser had it backwards. `border_fuzziness` decides how strictly land obeys a border: 100 cuts a perfectly straight line, low values let it spill over raggedly. The default is 20. It matters only where land meets a border you have set.

The shape itself comes from `clumping_factor`. The default is 8: 0 to 10 gives irregular land, 11 to 40 gives rounder land.

```rms
<LAND_GENERATION>
base_terrain WATER
create_land {
  terrain_type GRASS
  land_percent 25
  land_position 50 50
  left_border 15
  right_border 15
  top_border 15
  bottom_border 15
  border_fuzziness 5
  clumping_factor 8
}
```

---

### 29

> **They ask:** How do I put gold on one particular island and nowhere else?

**Vitruvius:** Give the island a number, and send the gold to that number.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 30
}
create_land {
  terrain_type GRASS
  land_position 50 50
  base_size 5
  number_of_tiles 150
  land_id 25
}
<OBJECTS_GENERATION>
create_object GOLD {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  place_on_specific_land_id 25
}
```

If two lands bear the same number, each receives its own gold.

---

### 30

> **They ask:** I want some deer on my map to hold far more food than others, as a reward for exploring. Is that possible?

**Vitruvius:** It is. `resource_delta` adds to what an object already holds, and `rnd` lets fortune choose the sum.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object DEER {
  number_of_objects 3
  number_of_groups 6
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 20
}
create_object DEER {
  number_of_objects 1
  number_of_groups 2
  set_gaia_object_only
  min_distance_to_players 40
  resource_delta rnd(300,900)
}
```

Three cautions. Write `rnd` without spaces. The extra food does not show when you test from the scenario editor. And use it on things that villagers can gather: a statue or a ruin will keep its secret for ever.

---

### 31

> **They ask:** How do I roll a six-sided die in XS?

**Vitruvius:** With `xsGetRandomNumberLH`. The low number is included and the high one is not, so ask for 1 and 7.

```xs
int rollDie() {
    return (xsGetRandomNumberLH(1, 7));
}
```

The function must be declared `int`, because it returns a number; a `void` returns nothing. Its cousin `xsGetRandomNumberMax(6)` gives 0 to 5.

---

### 32

> **They ask:** Write an XS rule that rings a bell in chat every minute and counts the minutes.

**Vitruvius:** A rule with an interval of 60 is the simplest water clock.

```xs
int minutesPassed = 0;

rule minuteBell
    active
    minInterval 60
    maxInterval 60
{
    minutesPassed = minutesPassed + 1;
    xsChatData("Minutes since the start: %d", minutesPassed);
}
```

There is no need for a rule that wakes every second and counts to sixty.

---

### 33

> **They ask:** How do I give a player 500 gold and 500 wood in XS?

**Vitruvius:** Read what they have, add the gift, and write it back.

```xs
void giveResources(int player = 1) {
    xsSetPlayerAttribute(player, cAttributeGold, xsPlayerAttribute(player, cAttributeGold) + 500);
    xsSetPlayerAttribute(player, cAttributeWood, xsPlayerAttribute(player, cAttributeWood) + 500);
}
```

Setting 500 without first reading would be a poor gift to anyone who already had 800.

---

### 34

> **They ask:** Write an XS function that gives player 1's Knights 20 more hitpoints.

**Vitruvius:** Knights are object 38. An old list says 74, but that is the Militia, and you would have knighted the wrong man.

```xs
const int KNIGHT = 38;

void upgradeKnights() {
    xsEffectAmount(cAddAttribute, KNIGHT, cHitpoints, 20, 1);
}
```

`cAddAttribute` adds to the present value; `cSetAttribute` would replace it. Cavaliers and Paladins are separate objects and need lines of their own. If you call this twice, the Knights gain 40.

---

### 35

> **They ask:** With AoE2ScenarioParser, can I write `unit.hitpoints = 200` to make a placed Militia stronger?

**Vitruvius:** Python will not complain, and nothing will happen. A placed unit has a position, an owner and a type, but no hitpoints of its own. Python merely pins your note to the air.

Use a trigger, which changes the soldier when the game begins:

```python
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario
from AoE2ScenarioParser.datasets.trigger_lists import Operation

scenario = AoE2DEScenario.from_file('my.aoe2scenario')
militia = [u for u in scenario.unit_manager.units[1] if u.unit_const == 74]
trigger = scenario.trigger_manager.add_trigger('Stronger militia')
if militia:
    trigger.new_effect.change_object_hp(quantity=100, operation=Operation.ADD,
                                        selected_object_ids=[u.reference_id for u in militia])
scenario.write_to_file('stronger.aoe2scenario')
```

I save under a new name, so the original stays safe.

---

### 36

> **They ask:** I have a folder of scenarios and want to see how many triggers each one has. Can Python do it?

**Vitruvius:** Gladly, and without altering a single file.

```python
from pathlib import Path
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario

for file in sorted(Path('scenarios').glob('*.aoe2scenario')):
    scenario = AoE2DEScenario.from_file(str(file))
    print(file.name, len(scenario.trigger_manager.triggers), 'triggers')
```

Should you later wish to *change* them all, save each under a new name. And do not switch every trigger on in passing: many are asleep on purpose, waiting for another to wake them.

---

### 37

> **They ask:** Export every unit in my scenario to a spreadsheet.

**Vitruvius:** One line for each unit, in a form any spreadsheet can open.

```python
import csv
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario

scenario = AoE2DEScenario.from_file('my.aoe2scenario')
with open('units.csv', 'w', newline='') as f:
    out = csv.writer(f)
    out.writerow(['player', 'object id', 'x', 'y'])
    for player, units in enumerate(scenario.unit_manager.units):
        for u in units:
            out.writerow([player, u.unit_const, u.x, u.y])
```

Player 0 is Gaia, who owns the trees, the gold and the sheep.

---

### 38

> **They ask:** How do I copy all the triggers from one scenario into another?

**Vitruvius:** Use `import_triggers`. If you simply append them to the list, their numbers clash with those already there, and a trigger may wake a stranger.

```python
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario

base = AoE2DEScenario.from_file('base.aoe2scenario')
extra = AoE2DEScenario.from_file('extra.aoe2scenario')
base.trigger_manager.import_triggers(extra.trigger_manager.triggers)
base.write_to_file('merged.aoe2scenario')
```

It renumbers the newcomers and mends the links between them. It does not bring the units, so any trigger that names a particular soldier must be pointed at a new one.

---

### 39

> **They ask:** I want my campaign to remember a score from the first scenario in the second. Will an `extern` variable in XS do it?

**Vitruvius:** No. `extern` lets other files in the *same* game see a variable; when that game ends, so does its memory. To carry something onward, write it to a file at the end of the first scenario:

```xs
void saveScore(int score = 0) {
    if (xsCreateFile(false)) {
        xsWriteInt(score);
        xsCloseFile();
    }
}
```

and read it at the start of the second:

```xs
int loadScore() {
    int score = 0;
    if (xsOpenFile("First Scenario")) {
        score = xsReadInt();
        xsCloseFile();
    }
    return (score);
}
```

The game names the file after the scenario, with the ending `.xsdat`, so "First Scenario" must match your first scenario's name. If the file is missing the score is 0. I have the functions from the reference but have not tried this in the game. In multiplayer, everyone needs the same file, or the game falls out of step.

---

### 40

> **They ask:** How can I see what a variable holds while my XS script runs?

**Vitruvius:** Let the script speak. `xsChatData` prints a line and puts a whole number where you write `%d`.

```xs
int score = 0;

void addPoint() {
    score = score + 1;
    xsChatData("[debug] score is now %d", score);
}
```

Mark such lines with a word like "[debug]", so that you can find and remove them before anyone else plays.

---

### 41

> **They ask:** In XS, make players 1 and 2 allies, and players 1 and 3 enemies.

**Vitruvius:** Name both players first and the stance after them. The fourth value, `true`, makes the feeling mutual.

```xs
void setAlliances() {
    xsSetDiplomacy(1, 2, cDiplomacyAlly, true);
    xsSetDiplomacy(1, 3, cDiplomacyEnemy, true);
}
```

Use the names, not numbers: ally is 0, neutral is 1 and enemy is 3. One old list gave 1 for enemy, and would have left you with a very polite war.

---

### 42

> **They ask:** What are the numbers of the commonest trigger conditions and effects in AoE2ScenarioParser?

**Vitruvius:** | Condition | Number | Effect | Number |
|---|---|---|---|
| OWN_OBJECTS | 3 | SEND_CHAT | 3 |
| OBJECTS_IN_AREA | 5 | CREATE_OBJECT | 11 |
| DESTROY_OBJECT | 6 | TASK_OBJECT | 12 |
| ACCUMULATE_ATTRIBUTE | 8 | DECLARE_VICTORY | 13 |
| TIMER | 10 | DISPLAY_INSTRUCTIONS | 20 |
| AI_SIGNAL | 12 | SCRIPT_CALL | 55 |

You rarely need them. In Python write `ConditionId.TIMER` or `EffectId.CREATE_OBJECT`, and the library supplies the number.

---

### 43

> **They ask:** Show me how to change a strategic number in an AI, and how to test one later.

**Vitruvius:** `set-strategic-number` writes it and `strategic-number` asks about it. Use only numbers that exist; a name that merely sounds right will stop the file from loading.

```per
(defrule
	(current-age >= castle-age)
=>
	(set-strategic-number sn-minimum-attack-group-size 8)
	(disable-self)
)

(defrule
	(strategic-number sn-minimum-attack-group-size >= 8)
=>
	(chat-to-allies "We attack only in strength now.")
	(disable-self)
)
```

---

### 44

> **They ask:** This does nothing: `xsEffectAmount(cSetAttribute, cHitpoints, cAttributeSet, 120, cInfantryClass);` I want player 1's infantry to have 120 hitpoints.

**Vitruvius:** The words are right but stand in the wrong places. The order is: effect, **who**, **what**, how much, which player.

```xs
void toughInfantry() {
    xsEffectAmount(cSetAttribute, cInfantryClass, cHitpoints, 120, 1);
}
```

`cAttributeSet` does not belong here. It is for player resources, with `cModResource`. The same order serves for speed (`cMovementSpeed`), sight (`cLineOfSight`) and the rest. To make every man 10% faster, use `cMulAttribute` with 1.1.

---

### 45

> **They ask:** I wrote `// boundary stones` in my map script and now it misbehaves. Are comments not allowed?

**Vitruvius:** They are, but with other marks. A map script knows only `/* like this */`, with a space inside each mark. The `//` belongs to XS; here the game tries to read your note as commands.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
/* boundary stones */
create_object STONE {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players 30
}
```

---

### 46

> **They ask:** In AI rules, must I write `greater-than` instead of `>`?

**Vitruvius:** Either will do. The parameter tables give both the words and the symbols, and the symbols are what most real scripts use: `<`, `<=`, `>`, `>=`, `==` and `!=`.

```per
(defrule
	(food-amount > 500)
	(can-train villager)
=>
	(train villager)
)
```

If a rule with a symbol fails, look elsewhere for the fault, beginning with the brackets.

---

### 47

> **They ask:** I want more loose trees on larger maps. I tried `set_scale_by_groups` inside `create_object`. Why is it ignored?

**Vitruvius:** It belongs to terrains and hills. Objects have a scaling command of their own, `set_scaling_to_map_size`:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object OAKTREE {
  number_of_objects 20
  set_scaling_to_map_size
  set_gaia_object_only
  min_distance_to_players 10
}
```

To scale by the number of players instead, use `set_scaling_to_player_number`. Choose one; they do not work together.

---

### 48

> **They ask:** How do I make broad, natural hills, spread fairly over the map?

**Vitruvius:** With more ground beneath a modest height. A hill rises one level at a time, so it needs a wide foot to look gentle.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<ELEVATION_GENERATION>
create_elevation 4 {
  base_terrain GRASS
  number_of_clumps 8
  number_of_tiles 1500
  set_scale_by_groups
  enable_balanced_elevation
}
```

`enable_balanced_elevation` corrects a habit of the game, which otherwise heaps hills towards the south. `clumping_factor` and `border_fuzziness` are not for hills; they belong to other sections.

---

### 49

> **They ask:** How do I set the nomad treaty to five minutes?

**Vitruvius:** You need not, and cannot. `force_nomad_treaty` takes no number.

```rms
<PLAYER_SETUP>
nomad_resources
force_nomad_treaty
```

The peace ends when every player has a Town Center, or after five minutes, whichever comes first. Until then nobody can fight, or build within ten tiles of another's Town Center. Many tournament maps leave it out, because it makes rival towns easier to find.

---

### 50

> **They ask:** Make me the land for a map of many small islands, with one for each player.

**Vitruvius:** Each `create_land` makes one piece, so for several islands write several. A distance between zones keeps them from growing together.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 25
  base_size 8
  other_zone_avoidance_distance 6
}
create_land {
  terrain_type GRASS
  land_percent 3
  land_position 50 50
  base_size 3
  zone 20
  other_zone_avoidance_distance 6
}
create_land {
  terrain_type GRASS
  land_percent 2
  base_size 3
  zone 21
  other_zone_avoidance_distance 6
}
```

Repeat the last piece with a new `zone` for each further island. `number_of_clumps` will not help here; it belongs to terrains.

---

### 51

> **They ask:** Set the gold cost of Loom to 25 for player 1. My old script used cSetTechCost.

**Vitruvius:** That effect no longer works in Definitive Edition. Use `cModifyTech`, and say which part of the technology you mean:

```xs
void cheapLoom() {
    xsEffectAmount(cModifyTech, 22, cAttrSetGoldCost, 25, 1);
}
```

22 is Loom. There are similar names for food, wood and stone.

---

### 52

> **They ask:** I put a desert at `land_position 50 90`, expecting it at the bottom of the screen. It appeared to the lower right. Why?

**Vitruvius:** Because the map is a diamond, and its corners are not where the numbers suggest.

| Corner on screen | land_position |
|---|---|
| West, left | 0 0 |
| North, top | 99 0 |
| East, right | 99 99 |
| South, bottom | 0 99 |

So 50 90 lies towards the edge between south and east. For the true south, take a small first number and a large second one:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_land {
  terrain_type DESERT
  land_percent 12
  land_position 12 88
  clumping_factor 15
}
```

For the frozen north, reverse them: 88 12.

---

### 53

> **They ask:** How do I open the game's data file with Python, change it, and save it without ruining my game?

**Vitruvius:** Work on a copy, never on the original. *Festina lente*: a minute of caution saves a reinstallation.

Install the library with `pip install genieutils-py`, copy `empires2_x2_p1.dat` into your working folder, and then:

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
print(dat.version, 'civilizations:', len(dat.civs))

# ... your changes go here ...

dat.save('changed.dat')
again = DatFile.parse('changed.dat')      # can it be read back?
print(len(again.civs) == len(dat.civs))
```

The command is `DatFile.parse`; there is no separate `load`, and you need not name a game version. The last two lines prove only that the file can be read, not that your change is wise. For that, put `changed.dat` in a mod of its own and start the game.

---

### 54

> **They ask:** With Python, give the Knight 20 more hitpoints, 1 more melee armour, a little more speed and sight, and a shorter training time.

**Vitruvius:** Each civilization keeps its *own copy* of every unit, so the change must be made for all of them. That is the step most people forget.

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
KNIGHT = 38
MELEE = 4            # armour class 4 is ordinary melee, 3 is pierce

for civ in dat.civs:
    knight = civ.units[KNIGHT]
    if knight is None:
        continue
    knight.hit_points += 20
    knight.speed += 0.05
    knight.line_of_sight += 1
    for armour in knight.type_50.armours:
        if armour.class_ == MELEE:
            armour.amount += 1
    for place in knight.creatable.train_locations:
        place.train_time = 25

dat.save('changed.dat')
```

The unit's number is its place in the list, so there is no need to search for it. The Cavalier (283) and Paladin (569) are separate units and remain unchanged. I have checked these names against the library, but not in the running game.

---

### 55

> **They ask:** How do I give a unit a bonus against cavalry in the data file?

**Vitruvius:** Add an attack of class 8, which is the cavalry class. Attacks live in `type_50.attacks`, not under `creatable`.

```python
from genieutils.unit import AttackOrArmor
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
MILITIA = 74
for civ in dat.civs:
    unit = civ.units[MILITIA]
    if unit is not None:
        unit.type_50.attacks.append(AttackOrArmor(class_=8, amount=10))

dat.save('changed.dat')
```

The bonus strikes only targets that have an armour value of the same class. If the unit already has an attack of class 8, raise that one instead of adding a second. I have checked these names against the library, but not in the running game.

---

### 56

> **They ask:** I set `projectile.blast_width` on my siege engine in the data file, and Python complains. Where is the blast width?

**Vitruvius:** In `type_50`, with the other combat values. The `projectile` part describes how a missile flies, not how widely it bursts.

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
MANGONEL = 280
for civ in dat.civs:
    engine = civ.units[MANGONEL]
    if engine is not None:
        engine.type_50.blast_width = 1.5

dat.save('changed.dat')
```

The number is a distance in tiles. Remember that your own men may stand within it. I have checked these names against the library, but not in the running game.

---

### 57

> **They ask:** Make every infantry unit cost gold instead of food in the data file.

**Vitruvius:** Turning the food to zero would merely make them cheaper. The cost must be *moved*, and if a unit already costs gold the two sums must be joined.

```python
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
FOOD, GOLD, INFANTRY = 0, 3, 6

for civ in dat.civs:
    for unit in civ.units:
        if unit is None or unit.class_ != INFANTRY or unit.creatable is None:
            continue
        costs = unit.creatable.resource_costs
        food = next((c for c in costs if c.type == FOOD), None)
        gold = next((c for c in costs if c.type == GOLD), None)
        if food is None:
            continue
        if gold is None:
            food.type = GOLD             # the same sum, in another coin
        else:
            gold.amount += food.amount
            food.amount = 0

dat.save('changed.dat')
```

Two traps. In the data file the infantry class is 6; the number 906 belongs to map scripts and AI files. And costs are in `creatable.resource_costs`, while `resource_storages` is what a unit *carries*. I have checked these names against the library, but not in the running game.

---

### 58

> **They ask:** How do I clone the Knight into a new unit, a Roman Cataphract, in the data file?

**Vitruvius:** A unit's number is its place in the list, so you cannot simply choose 901. The new unit goes at the end, for every civilization, and receives the number of that place.

```python
import copy
from genieutils.datfile import DatFile

dat = DatFile.parse('empires2_x2_p1.dat')
KNIGHT = 38
new_id = len(dat.unit_headers)
assert all(len(civ.units) == new_id for civ in dat.civs)

dat.unit_headers.append(copy.deepcopy(dat.unit_headers[KNIGHT]))
for civ in dat.civs:
    unit = copy.deepcopy(civ.units[KNIGHT])
    if unit is not None:
        unit.id = unit.copy_id = unit.base_id = new_id
        unit.name = 'CATAPHRACT'
        unit.hit_points += 20
    civ.units.append(unit)

dat.save('changed.dat')
print('The new unit is number', new_id)
```

`unit_headers` has one entry for each unit, so it must grow as well. The name shown on screen comes from the text files, not from `unit.name`, and the twin still shares the Knight's button in the Stable until you give it another. I have checked these names against the library, but not in the running game. Test this one with special care.

---

### 59

> **They ask:** My map script does not recognize VILLAGER. Must I write `#include_drs random_map.def` at the top?

**Vitruvius:** No. The game always includes `random_map.def` by itself, and `VILLAGER` is defined there. Look instead for a fault nearby: a missing space, or a comment that was never closed. The names must be in capitals.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object VILLAGER {
  number_of_objects 3
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}
```

A name that is *not* predefined is another matter. For that you need a `#const` line with the right number.

---

### 60

> **They ask:** On an island map, how do I join only the lands of allies with shallows?

**Vitruvius:** Use `create_connect_teams_lands`. It joins members of one team and nobody else.

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 40
  base_size 9
  other_zone_avoidance_distance 10
}
<CONNECTION_GENERATION>
create_connect_teams_lands {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  terrain_size WATER 2 1
}
```

A causeway may still wander through enemy land if that is the cheaper way. In the scenario editor every player is on a team of their own, so you will see no causeway there until you set alliances in the diplomacy tab.

---

### 61

> **They ask:** I set `terrain_cost WATER 25` and no bridge appears. Is 25 above some limit?

**Vitruvius:** No, 25 is allowed; the guide gives a limit above four billion. A high cost makes a path take the long way round, but does not forbid it. Only **0**, or less, forbids it altogether.

The usual culprit is that the path exists but changes nothing, because the sea beneath it was never named. Name every kind of water on your map:

```rms
<LAND_GENERATION>
base_terrain WATER
create_player_lands {
  terrain_type GRASS
  land_percent 40
  base_size 9
  other_zone_avoidance_distance 10
}
<CONNECTION_GENERATION>
create_connect_all_lands {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  terrain_cost WATER 5
  terrain_size WATER 2 0
}
```

To see where the paths run, use `default_terrain_replacement ROAD` for one test. It paints them all, and you will know at once whether the fault lies in the road or in the paving.

---

### 62

> **They ask:** What do `terrain_cost` and `terrain_size` each do in a connection?

**Vitruvius:** One chooses the route, the other its breadth.

- `terrain_cost WATER 5`: how dear it is to cross water. The path seeks the cheapest way, even if it is longer. Numbers from 1 to 15 suffice for most maps, and 0 forbids the terrain.
- `terrain_size WATER 2 1`: when the path crosses water, change everything within 2 tiles, give or take 1. The width is a radius, so 2 makes a road about five tiles broad. A radius of 0 still leaves a path one tile wide.

Neither changes any terrain by itself. That is the work of `replace_terrain`.

---

### 63

> **They ask:** I want players separated by thick forest, with one narrow pass that a few men can hold.

**Vitruvius:** A Thermopylae among the trees. Fill the land between players with forest, then cut the pass with a connection of small `terrain_size`.

```rms
<LAND_GENERATION>
base_terrain FOREST
create_player_lands {
  terrain_type GRASS
  land_percent 40
  other_zone_avoidance_distance 14
}
<CONNECTION_GENERATION>
create_connect_all_players_land {
  replace_terrain FOREST DIRT
  terrain_size FOREST 1 0
}
```

The size is a radius, so 1 gives a pass about three tiles wide. The width comes from the size alone: a high `terrain_cost` would only send the path elsewhere. Bear in mind that players can fell trees, so in a long game no pass stays narrow.

---

### 64

> **They ask:** What does `set_circular_placement` measure: the distance from the middle of the map, or from the player?

**Vitruvius:** From the player, when the object belongs to one. It makes `min_distance_to_players` and `max_distance_to_players` a true circle. Without it they are a square, whose corners lie much farther away.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object SHEEP {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  set_circular_placement
  min_distance_to_players 8
  max_distance_to_players 9
}
```

It does not arrange anything around the centre of the map, and it does not seat the players. If you surround a town with walls, leave it out: those are traditionally square.

---

### 65

> **They ask:** What is the difference between `terrain_mask 1` and `terrain_mask 2`? Is one lighter and the other heavier?

**Vitruvius:** They do look different, but the great difference is which soil rules.

- `terrain_mask 1` lays the new terrain **over** the old. It looks blended, yet still *behaves* like the old one.
- `terrain_mask 2` lays the new terrain **under** the old, and the ground now behaves like the new one.

So a forest painted over grass with mask 1 is only a leafy floor, without trees. With mask 2 it is a forest indeed.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<TERRAIN_GENERATION>
create_terrain DIRT {
  base_terrain GRASS
  land_percent 12
  number_of_clumps 25
  terrain_mask 1
}
```

For mere decoration, 1 is the safe choice.

---

### 66

> **They ask:** Should I use `group_variance` to make the players' starting gold look more natural?

**Vitruvius:** Not for starting gold. Each group is varied separately, so one player might receive eight pieces and another six. Nature may be unjust; a fair map may not.

Use it for the neutral treasures in the wild:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object DEER {
  number_of_objects 4
  group_variance 2
  number_of_groups 8
  set_loose_grouping
  set_gaia_object_only
  min_distance_to_players 25
}
```

At least one object is always placed, however low the dice fall.

---

### 67

> **They ask:** Why do all my hills gather toward the bottom of the map?

**Vitruvius:** It is an old habit of the generator, not your fault. Definitive Edition offers a cure that is switched *off* by default:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<ELEVATION_GENERATION>
create_elevation 5 {
  base_terrain GRASS
  number_of_clumps 12
  number_of_tiles 1500
  set_scale_by_groups
  enable_balanced_elevation
}
```

A slight leaning to the south remains even so. The guide advises using the command always.

---

### 68

> **They ask:** My players have `actor_area_radius 100`, the gold avoids that area, and no gold appears at all. Why?

**Vitruvius:** Because you have declared the whole province forbidden. The radius is measured in tiles and reaches out on every side: 100 covers a map of 200 tiles from edge to edge. An object with no permitted place is silently left out.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
  actor_area 50
  actor_area_radius 15
}
create_object GOLD {
  number_of_objects 5
  number_of_groups 8
  set_tight_grouping
  set_gaia_object_only
  avoid_actor_area 50
}
```

An actor area forbids nothing by itself. Only objects that say `avoid_actor_area` with the same number respect it. And use any number but 0, for 0 means "no area".

---

### 69

> **They ask:** My objects look wrong on the hills. Must I write the OBJECTS section after the ELEVATION section?

**Vitruvius:** The order in which you *write* the sections does not matter. The game always works in its own order: lands, elevation, cliffs, terrains, connections, and objects last. So the hills are raised before anything is set upon them, whatever your file looks like.

Writing them in that order is still good manners toward the reader. But if something looks wrong on a hill, seek the cause elsewhere. The guide mentions that the order of *definitions* matters: a name must be defined higher in the file than the place where it is used.

---

### 70

> **They ask:** Just give me a perfectly flat map of grass, without hills or water.

**Vitruvius:** Certainly. Plain ground has its uses, above all for testing.

```rms
<PLAYER_SETUP>
random_placement
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  number_of_objects 3
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 9
}
```

It is flat because there is no elevation section, not because of any command that flattens it. There are no resources yet; tell me if you want wood, gold and food as well.

---

### 71

> **They ask:** How can one map script choose snow or desert at random, with different trees for each?

**Vitruvius:** Throw the dice once, then give every climate the same set of names. The rest of the script uses only those names.

```rms
start_random
percent_chance 40
  #define SNOWY
percent_chance 30
  #define SANDY
end_random

if SNOWY
  #const SOIL 32
  #const WOODS 21
elseif SANDY
  #const SOIL 14
  #const WOODS 13
else
  #const SOIL 0
  #const WOODS 10
endif

<LAND_GENERATION>
base_terrain SOIL
create_player_lands {
  terrain_type SOIL
  land_percent 40
}
<TERRAIN_GENERATION>
create_terrain WOODS {
  base_terrain SOIL
  land_percent 12
  number_of_clumps 10
}
```

The remaining 30 in 100 fall to the `else`, which is temperate grass. Do not give `SOIL` a value at the top and another later on: a name should be given its number once, and in one place.

---

### 72

> **They ask:** How do I make a snowy map look cold and a desert map look warm?

**Vitruvius:** With `color_correction`, which tints the whole picture. One line suffices:

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<TERRAIN_GENERATION>
start_random
percent_chance 50
  color_correction CC_WINTER
percent_chance 50
  color_correction CC_DESERT
end_random
```

Choose one that suits your terrain; there are also `CC_AUTUMN`, `CC_JUNGLE`, `CC_EVENING` and others. A player who has turned off "Map Lighting" will not see it, so it must be an ornament, never a sign the player has to read.

---

### 73

> **They ask:** Make every gold and stone mine on my map last much longer.

**Vitruvius:** Mines belong to Gaia, so this is a proper use of `GAIA_SET_ATTRIBUTE`.

```rms
<PLAYER_SETUP>
random_placement
effect_amount GAIA_SET_ATTRIBUTE GOLD ATTR_STORAGE_VALUE 5000
effect_amount GAIA_SET_ATTRIBUTE STONE ATTR_STORAGE_VALUE 5000
```

Each piece now holds 5,000. I would not call it endless, but few games will see the bottom.

---

### 74

> **They ask:** In a map script, how do I give all infantry 2 more pierce armour?

**Vitruvius:** Armour is written as one number that holds two facts: the class of armour times 256, plus the amount. Pierce is class 3, so +2 pierce is 3 × 256 + 2 = 770.

```rms
<PLAYER_SETUP>
random_placement
effect_amount ADD_ATTRIBUTE INFANTRY_CLASS ATTR_ARMOR 770
```

For ordinary melee armour the class is 4, so +2 would be 1026. If you wrote only 2, you would be adding to class 0, which is not what you meant. I have not run this in the game, so check the armour shown on a Militia.

---

### 75

> **They ask:** I set `override_map_size 120`. Will my `land_position` coordinates now be in tiles?

**Vitruvius:** No. `land_position` is a percentage, from 0 to 99, on every size of map. That is its great virtue: a design scales without any change.

`create_actor_area`, on the other hand, is measured in **tiles**. If your script uses it, a fixed size is a real help, because the numbers then always fit.

---

### 76

> **They ask:** Can Python work out eight land positions in a ring for my map?

**Vitruvius:** Gladly; a circle is only sine and cosine.

```python
from math import cos, sin, pi

count, radius = 8, 35                # radius in percent of the map
for i in range(count):
    angle = 2 * pi * i / count
    x = round(50 + radius * cos(angle))
    y = round(50 + radius * sin(angle))
    print(f'create_land {{\n  terrain_type DIRT\n  land_position {x} {y}\n  land_percent 1\n}}')
```

Paste the printed lands into your `<LAND_GENERATION>` section. Keep every coordinate between 0 and 99. For a spiral, let the radius grow a little with each step.

---

### 77

> **They ask:** How can Python write a small random map script for me?

**Vitruvius:** Treat the script as plain text and fill in the parts that change.

```python
TEMPLATE = '''/* made by Python */
<PLAYER_SETUP>
random_placement
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {{
  terrain_type GRASS
  land_percent {land}
}}
<TERRAIN_GENERATION>
create_terrain FOREST {{
  base_terrain GRASS
  land_percent {forest}
  number_of_clumps 10
}}
<OBJECTS_GENERATION>
create_object TOWN_CENTER {{
  set_place_for_every_player
  max_distance_to_players 0
}}
'''
with open('made.rms', 'w', encoding='utf-8') as f:
    f.write(TEMPLATE.format(land=40, forest=12))
```

Because Python uses the brackets itself, each `{` of the map script is doubled in the template. And comments must be `/* like this */`, with spaces inside; `//` is not a comment in a map script.

---

### 78

> **They ask:** Why does `create_connect_to_player_land` do nothing in my map script?

**Vitruvius:** Because no such command exists, however reasonable it sounds. The map reader skips what it does not know without a word of complaint. The real ones are:

- `create_connect_all_players_land`: all players to one another
- `create_connect_teams_lands`: allies only
- `create_connect_all_lands`: every land, neutral ones too
- `create_connect_same_land_zones`: lands of the same zone
- `create_connect_land_zones`: two zones that you name
- `create_connect_to_nonplayer_land`: players to the neutral lands

---

### 79

> **They ask:** My XS file says `#include_drs random_map.def`. How do I really include another XS file?

**Vitruvius:** That command belongs to map scripts. In XS, write `include` without the hash, the name in quotation marks, and a semicolon:

```
include "constants.xs";
```

One exception: the tool ADEX, which joins several files into one before the game sees them, wants `#include "constants.xs"`, with the hash and without the semicolon. It leaves the game's own form untouched and does not join that file.

---

### 80

> **They ask:** XS rejects my line `#const MAX_VILLAGERS 100`. What is the proper way?

**Vitruvius:** `#const` is the language of map scripts. In XS a constant has a type, an equals sign and a semicolon:

```xs
const int MAX_VILLAGERS = 100;

void tellTheLimit() {
    xsChatData("The limit is %d villagers.", MAX_VILLAGERS);
}
```

The two languages are cousins who share a house, but not a grammar.

---

### 81

> **They ask:** How do I use adex.py to join my XS files into one?

**Vitruvius:** In `main.xs`, call the other files with `#include "helpers.xs"`: with the hash, and without a semicolon. ADEX ignores the game's own `include "helpers.xs";`. Then give it the main file and the name of the result:

```bash
python adex.py xs/main.xs --out xs/output.xs
python adex.py xs/main.xs --out xs/output.xs --paths my_includes more_includes
```

The second form tells it where else to look for included files. The only other options are `--no-libs` and `--version`; there is no `-i`. Edit `main.xs` and never `output.xs`, since the next run writes it anew.

---

### 82

> **They ask:** How should my AI react when an enemy builds a Wonder?

**Vitruvius:** With every soldier it has. An enemy Wonder is a clock, so the rule should look for it and then strike.

```per
(defrule
	(players-building-type-count any-enemy wonder >= 1)
=>
	(set-strategic-number sn-percent-attack-soldiers 100)
	(set-strategic-number sn-percent-civilian-explorers 0)
)

(defrule
	(players-building-type-count any-enemy wonder >= 1)
	(military-population >= 10)
	(attack-soldier-count < 1)
=>
	(attack-now)
)
```

The second rule waits for at least ten soldiers, and does not repeat the order while men are already marching. This sends an army at the enemy; it does not promise that they choose the Wonder first. I have not seen it played.

---

### 83

> **They ask:** My AI sends its soldiers against walls in twos and threes. How do I make it wait for a real army?

**Vitruvius:** Do not trouble with the size of attack groups at first. Let the AI count its army, and give the order only when it is large enough.

```per
(defrule
	(military-population >= 25)
	(attack-soldier-count < 1)
=>
	(set-strategic-number sn-percent-attack-soldiers 80)
	(attack-now)
)
```

One man in five stays at home. Our reference says that `sn-percent-attack-soldiers` generally works better than setting a number of attack groups. Against walls, make sure that rams or other siege engines are among the twenty-five.

---

### 84

> **They ask:** How can my AI notice that an enemy has reached the Castle Age while I am still in the Feudal Age, and answer it?

**Vitruvius:** Compare the two ages, then prepare for knights.

```per
(defrule
	(current-age == feudal-age)
	(players-current-age any-enemy >= castle-age)
=>
	(set-strategic-number sn-food-gatherer-percentage 50)
	(set-strategic-number sn-wood-gatherer-percentage 30)
	(set-strategic-number sn-gold-gatherer-percentage 20)
	(set-strategic-number sn-stone-gatherer-percentage 0)
	(disable-self)
)

(defrule
	(players-current-age any-enemy >= castle-age)
	(can-train spearman-line)
=>
	(train spearman-line)
)
```

The four percentages add up to 100, as they should. Spearmen cost no gold, and are the classic answer to cavalry. The exact numbers are mine: treat them as a beginning, and adjust them by watching games.

---

### 85

> **They ask:** My AI starts beside a lake full of fish. How do I make it fish?

**Vitruvius:** It needs a dock and boats. No strategic number will put a villager in a boat.

```per
(defrule
	(building-type-count-total dock < 1)
	(can-build dock)
=>
	(build dock)
)

(defrule
	(building-type-count dock >= 1)
	(unit-type-count-total fishing-ship < 6)
	(can-train fishing-ship)
=>
	(train fishing-ship)
)
```

The `-total` facts also count what is still being built or trained, so the AI does not order a seventh boat while the sixth is in the yard.

---

### 86

> **They ask:** With Python, add a Knight and five Villagers for player 1 to my scenario.

**Vitruvius:** Name the units rather than their numbers, and you cannot summon a mill by mistake.

```python
from AoE2ScenarioParser.datasets.players import PlayerId
from AoE2ScenarioParser.datasets.units import UnitInfo
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario

scenario = AoE2DEScenario.from_file('my.aoe2scenario')
units = scenario.unit_manager
units.add_unit(player=PlayerId.ONE, unit_const=UnitInfo.KNIGHT.ID, x=20.5, y=20.5)
for i in range(5):
    units.add_unit(player=PlayerId.ONE, unit_const=UnitInfo.VILLAGER_MALE.ID, x=22.5 + i, y=22.5)

scenario.write_to_file('with_units.aoe2scenario')
```

The half added to each coordinate sets a unit in the middle of its tile. Save under a new name, so that the original survives your experiments.

---

### 87

> **They ask:** With Python, turn all grass in my scenario into dirt, and make a small lake in the corner.

**Vitruvius:** Walk over the tiles once for the dirt, and once more for the lake.

```python
from AoE2ScenarioParser.datasets.terrains import TerrainId
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario

scenario = AoE2DEScenario.from_file('my.aoe2scenario')
land = scenario.map_manager
for tile in land.terrain:
    if tile.terrain_id == TerrainId.GRASS_1:
        tile.terrain_id = TerrainId.DIRT_1

for x in range(5, 12):
    for y in range(5, 12):
        land.get_tile(x, y).terrain_id = TerrainId.WATER_AZURE

scenario.write_to_file('painted.aoe2scenario')
```

Look before you drown anyone: units already standing on those tiles are not moved. `GRASS_1` is only one kind of grass, and the others stay green.

---

### 88

> **They ask:** How do I raise a hill in a scenario with Python?

**Vitruvius:** Use `set_elevation`. It also slopes the ground around the hill, as the editor does. If you change single tiles by hand, you get a step instead of a slope.

```python
from AoE2ScenarioParser.scenarios.aoe2_de_scenario import AoE2DEScenario

scenario = AoE2DEScenario.from_file('my.aoe2scenario')
scenario.map_manager.set_elevation(3, 20, 20, 25, 25)      # height, then two corners
scenario.write_to_file('hill.aoe2scenario')
```

The slope needs room: a hill of height 3 also changes the tiles near it. Elevation makes hills only, never cliffs; those are objects of their own.

---

[Next page](restored_v1_02.md)
