"""Siege and fortification lessons, built by build_warfare_training.py.
{id} is a quotation from PASSAGES. [[ram>castle]] is a number of blows, worked out from the game data.
"""
import json
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / 'Reference/aoe2techtree-master/data/data.json'
UNITS = {'ram': '1258', 'siegeram': '548', 'treb': '42', 'petard': '440', 'mangonel': '280', 'cannon': '36', 'knight': '38'}
BUILDINGS = {'palisade': '72', 'stone': '117', 'fortified': '155', 'tower': '79', 'keep': '235', 'castle': '82', 'tc': '109'}


def blows(unit, building):
    """Blows needed with no technologies or civilization bonuses, on level ground."""
    d = json.loads(DATA.read_text(encoding='utf-8'))['data']
    u, b = d['units'][UNITS[unit]], d['buildings'][BUILDINGS[building]]
    armour = {a['Class']: a['Amount'] for a in b['Armours']}
    damage = max(1, sum(max(0, a['Amount'] - armour[a['Class']]) for a in u['Attacks'] if a['Class'] in armour))
    return -(-b['HP'] // damage)


PASSAGES = {
    'avoid': ('suntzu', '3.4', 'The rule is, not to besiege walled cities if it can possibly be avoided.', 'A siege is the last choice, not the first.'),
    'ants': ('suntzu', '3.5', 'one-third of his men are slain, while the town still remains untaken.', 'An impatient assault can cost an army and gain nothing.'),
    'nosiege': ('suntzu', '3.6', 'he captures their cities without laying siege to them;', 'The best siege is the one made unnecessary.'),
    'mock': ('caesar', '2.30', 'For what purpose was so vast a machine constructed at so great a distance?', 'Defenders laughed at a tower until it moved.'),
    'moving': ('caesar', '2.31', 'startled by the new and unaccustomed sight, they sent ambassadors to Caesar', 'An engine can win by fear alone.'),
    'countermine': ('caesar', '7.22', 'by splicing the upright timbers of their own towers, they equalled the height of ours, as fast as the mound had daily raised them,', 'A good defence grows as the attack grows.'),
    'murus': ('caesar', '7.23', 'the stone protects it from fire, and the wood from the battering ram,', 'Two materials can cover each other\'s weakness.'),
    'mound': ('caesar', '7.24', 'in twenty-five days raised a mound three hundred and thirty feet broad and eighty feet high.', 'Labour is a siege weapon.'),
    'corn': ('caesar', '7.71', 'he had barely corn for thirty days, but could hold out a little longer by economy.', 'Hunger sets the clock of a siege.'),
    'fewer': ('caesar', '7.73', 'in order that the fortifications might be defensible by a small number of soldiers.', 'Obstacles free men for other work.'),
    'lily': ('caesar', '7.73', 'They called this a lily from its resemblance to that flower.', 'Soldiers name even their traps.'),
    'outer': ('caesar', '7.74', 'fortifications of the same kind in every respect, and separate from these,', 'A besieger may need a wall against the relief army.'),
    'crescent': ('thucydides', '2.76', 'built a new one in the form of a crescent running in towards the town;', 'A second wall turns a breach into a trap.'),
    'beams': ('thucydides', '2.76', 'snapped off the nose of the battering ram.', 'Simple weights can defeat a costly engine.'),
    'bricks': ('thucydides', '3.20', "Ladders were made to match the height of the enemy's wall, which they measured by the layers of bricks,", 'Patient observation replaces a measuring rod.'),
    'storm': ('thucydides', '3.22', 'they waited for a stormy night of wind and rain and without any moon,', 'Weather can be an ally.'),
    'genius': ('polybius1', '8.5', 'the genius of one man is more effective than any numbers whatever.', 'Skill in defence can outweigh numbers.'),
    'ranges': ('polybius1', '8.7', 'Archimedes had constructed catapults to suit every range;', 'Overlap long, middle and short range.'),
    'nostorm': ('polybius1', '8.9', 'they never again ventured to attempt a storm.', 'A strong defence forces a blockade.'),
    'vessels': ('polybius2', '21.28', 'they listened for the noise of the digging outside.', 'Mines can be found by sound.'),
    'gates': ('vitruvius', '1.5.2', 'the right hand side of the assailants, unprotected by their shields, will be next the wall.', 'Bend the road to the gate.'),
    'round': ('vitruvius', '1.5.5', 'Square towers are sooner shattered by military engines, for the battering rams pound their angles to pieces;', 'Round towers resist rams better.'),
    'ramorigin': ('vitruvius', '10.13.1', 'they took a beam, and, raising it with their hands, and driving the end of it repeatedly against the top of the wall,', 'The ram began as a beam in men\'s hands.'),
    'swamp': ('vitruvius', '10.16.7', 'came to a stop in the swamp made by the moisture, and could not be moved forwards, nor later even backwards.', 'Spoil the ground and you spoil the engine.'),
    'wiseplans': ('vitruvius', '10.16.8', 'in works of defence, not merely machines, but, most of all, wise plans must be prepared.', 'Plans outrank machines.'),
}

WALLED = '''```rms
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 30
  base_size 12
  circle_radius 30
}

<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 9
  number_of_clumps 14
  set_scale_by_groups
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas 23
}

<OBJECTS_GENERATION>
/* The town center comes first: the walls take their centre from it. */
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
/* Equal distances keep the ring free of gaps. The game adds the gates. */
create_object WALL {
  set_place_for_every_player
  min_distance_to_players 18
  max_distance_to_players 18
}
create_object WATCH_TOWER {
  number_of_objects 4
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 15
  temp_min_distance_group_placement 14
}
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 11
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 13
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 13
}
/* The richer gold lies outside, so no one can sit at home for ever. */
create_object GOLD {
  number_of_objects 7
  number_of_groups 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 24
  max_distance_to_players 32
}
```'''
HUNGER = '''```xs
// Player 2 is besieged. Every 5 seconds the town eats 10 food.
rule siegeHunger
    inactive
    minInterval 5
    maxInterval 5
{
    float food = xsPlayerAttribute(2, cAttributeFood);
    if (food > 10.0) {
        xsSetPlayerAttribute(2, cAttributeFood, food - 10.0);
    } else {
        xsSetPlayerAttribute(2, cAttributeFood, 0.0);
    }
}

void beginSiegeHunger() {
    xsEnableRule("siegeHunger");
}

void endSiegeHunger() {
    xsDisableRule("siegeHunger");
}
```'''
RAMS = '''```per
(defrule
	(unit-type-count-total battering-ram-line < 4)
	(can-train battering-ram-line)
=>
	(train battering-ram-line)
)
```'''
EXERCISES = [
 ('How many battering ram hits does it take to destroy a stone wall in AoE2 DE?', '[[ram>stone]] hits for one stone wall segment, with no technologies or civilization bonuses. A fortified wall takes [[ram>fortified]], and a palisade takes [[ram>palisade]].'),
 ('How many trebuchet shots to destroy a castle?', '[[treb>castle]] hits, with no technologies on either side. Misses are extra, and villagers repairing the castle will raise the count.'),
 ('How many petards does it take to break a stone wall, a fortified wall and a castle?', 'With no technologies on either side:\n- **Stone wall:** [[petard>stone]]\n- **Fortified wall:** [[petard>fortified]]\n- **Castle:** [[petard>castle]]\n\nThe petard has a special bonus against walls and gates, which is why it opens a wall so easily and a castle so dearly.'),
 ('Which siege weapon should I use against walls and castles in AoE2 DE?', 'Match the engine to the task. Hits needed, with no technologies on either side:\n\n| Weapon | Stone wall | Fortified wall | Castle |\n|---|---|---|---|\n| Battering ram | [[ram>stone]] | [[ram>fortified]] | [[ram>castle]] |\n| Trebuchet | [[treb>stone]] | [[treb>fortified]] | [[treb>castle]] |\n| Bombard cannon | [[cannon>stone]] | [[cannon>fortified]] | [[cannon>castle]] |\n| Mangonel | [[mangonel>stone]] | [[mangonel>fortified]] | [[mangonel>castle]] |\n\nThe trebuchet works from 16 tiles away, twice the reach of a castle before upgrades. The ram must touch the wall, but shrugs off arrows. The mangonel is made for crowds, not masonry.\n\nWhichever you choose, send soldiers with it. An engine alone is a gift to the defender.'),
 ('Why are rams so good against arrows but die to swordsmen?', 'A battering ram has 180 pierce armour, so ordinary arrows do only 1 damage each. Its melee armour is -3, so every sword stroke does 3 extra. Guard your rams against infantry and cavalry, not archers.'),
 ('What does Sun Tzu say about besieging cities?', 'He would rather you did not. {avoid}\n\nHe counts three months to prepare the shelters and engines, and three more to heap up mounds. If the general loses patience and throws his men at the walls, {ants}\n\nThe skilful leader takes another road: {nosiege}\n\nIn a game, that may mean raiding the villagers outside the wall while the enemy polishes the towers within.'),
 ('How did Caesar besiege Alesia?', 'With the spade as much as the sword. Vercingetorix held a town on a hill, and Caesar chose to shut him in rather than climb.\n\n- **Ditches:** one of twenty feet, then two of fifteen, the inner one filled with river water where the ground was low.\n- **Rampart:** twelve feet high, with battlements, and turrets eighty feet apart.\n- **Traps:** rows of sharpened branches, hidden pits with stakes, and iron hooks. Of the pits he says: {lily} All this was done {fewer}\n- **A second ring:** facing outward against the relief army, he built {outer}\n\nInside, hunger did its slow work. Vercingetorix reckoned that {corn}'),
 ('Why did Caesar build two rings of walls at Alesia?', 'Because he was about to be besieged while besieging. The inner ring held Vercingetorix in. The outer one, fourteen miles around, faced the army coming to rescue him. Caesar describes it as {outer}\n\nHe also ordered thirty days of corn and forage brought in, so that no one would have to go out for food at the worst moment.\n\nIt makes a splendid scenario, for the player must watch two fronts with one army.'),
 ('What happened when the Gauls first saw a Roman siege tower?', 'First they laughed. The Aduatuci watched it rise far from their wall and called out: {mock}\n\nThen it began to roll. They were {moving} to ask for peace.\n\nA fine moment for a scenario: let the tower\'s approach change the defenders\' mood through a message, before a single blow is struck.'),
 ('How is the AoE2 siege tower different from a real one?', 'In the game it is a ferry. It carries up to 10 units and sets them down on the far side of a wall. Mounted units cannot use it, and it has no attack of its own.\n\nReal towers did more. They lifted archers and engines above the battlements, and so swept the wall clear. That is why, at Avaricum, the Gauls kept raising their own towers: {countermine}\n\nIn a scenario you can suggest this by posting archers beside the tower as it advances.'),
 ('How did defenders fight back against battering rams?', 'With wit, mostly. Three devices from the old books:\n\n1. **The noose.** At Marseilles, defenders caught the ram\'s head in a loop and hauled it up with a capstan. The Plataeans lassoed engines too.\n2. **The falling beam.** The Plataeans hung great beams on chains and let them drop. The blow {beams}\n3. **The right wall.** Gallic walls mixed timber and stone, for {murus}\n\nIn the game the remedy is plainer: open the gate and send out swordsmen, for rams are weak in melee.'),
 ('What was a murus gallicus?', 'It is the modern name for the Gallic wall Caesar describes at Avaricum: rows of long timber beams, packed with earth and faced with large stones, layer upon layer.\n\nHe admired it as an engineer. In his words, {murus} He also thought it rather handsome.'),
 ('How were tunnels used in ancient sieges, and how were they stopped?', 'Attackers dug to bring down a wall, or to come up inside the town. Defenders dug to meet them.\n\n- **Listening:** at Ambracia the defenders set thin bronze vessels along a trench. Walking past, {vessels} The bronze trembled at each stroke.\n- **Smoke:** they then broke into the Roman tunnel and blew in the smoke of burning feathers. No one could bear it.\n- **Water:** at Marseilles, I recorded in my tenth book, the townsmen let a great basin of water pour into the mines.\n\nAoE2 has no working mines of this kind, so a scenario must stage them: a warning message, a timer, then a stretch of wall that collapses unless the player reaches the right spot first.'),
 ('Did Archimedes burn the Roman ships with mirrors?', 'It is a splendid tale, but Polybius does not tell it, and he is our earliest full witness to the siege. What he does describe is wonder enough: catapults, an iron hand that lifted ships by the prow, and stones and beams dropped on those who came close.\n\nOn the ranges he is precise: {ranges} There was no safe distance from which to attack.\n\nIf you want the mirrors in a scenario, use them gladly, and call them legend.'),
 ('What can Archimedes teach me about defending a base?', 'Polybius drew the moral himself: {genius} So leave no comfortable distance. {ranges} Far off, the Romans met the great engines; nearer, the smaller ones; at the wall itself, archers shooting through loopholes.\n\nIn the game, layer your defence the same way:\n- **Far:** trebuchets or bombard cannons behind the wall.\n- **Middle:** castles and towers whose ranges overlap.\n- **Near:** Murder Holes, which lets towers and castles strike enemies at their very foot.\n\nAt Syracuse it worked so well that {nostorm} They settled down to starve the city instead, so mind your food as well.'),
 ('Vitruvius, how would you design a city wall?', 'Gladly, for this is my own craft. From my first book, five rules:\n\n1. **Dig to solid ground** and make the foundations thicker than the wall above.\n2. **Push the towers forward** so they can strike attackers from the side, and set them no more than a bowshot apart.\n3. **Prefer round towers.** {round}\n4. **Bend the road to the gate**, so that {gates}\n5. **Avoid sharp corners** in the wall, for they shelter the enemy more than the citizen.\n\nIn the game a tower\'s shape changes nothing, but its position does. Rule two serves you directly. Rule four has no shieldless side to exploit there, but a longer road still keeps attackers under fire.'),
 ('What was the siege of Avaricum like?', 'Wet, cold and stubborn. Through mud and constant rain, Caesar\'s legions {mound}\n\nThe Gauls answered with everything they had. They raised their towers as the mound rose, dug beneath it, and one night set it alight from below while men sallied from two gates.\n\nCaesar never forgot one sight. A Gaul stood before the gate, throwing balls of tallow into the fire. A dart killed him. The next man stepped over the body and took his place, then a third, then a fourth.\n\nFor a scenario, let the mound rise by stages, and give the defenders one night to burn it.'),
 ('Who invented the battering ram?', 'I told the story in my tenth book, as it was told to me. The Carthaginians, besieging Cadiz, had taken an outwork and had no iron tools to pull it down. So {ramorigin} and broke it down course by course.\n\nA carpenter of Tyre then hung the beam from a mast, and Geras of Chalcedon gave it wheels and a roof of hides. Treat it as a tradition rather than proven history, for older peoples also battered walls.'),
 ('Tell me about the great siege tower at Rhodes.', 'Demetrius, called Poliorcetes, brought against Rhodes a tower one hundred and thirty-five feet high. The Rhodians had just dismissed their old architect, Diognetus, in favour of a man with a clever model. The model\'s maker now confessed that he could do nothing.\n\nSo they begged Diognetus to return. He pierced the wall and had the whole city pour water, filth and mud through it by night. Next day the tower {swamp}\n\nMy conclusion then is my conclusion now: {wiseplans}'),
 ('How did the Plataeans hold out against a much larger army?', 'By answering every device with another. The Peloponnesians raised a mound against the wall. The Plataeans:\n\n- built their own wall higher, screened with hides against fire;\n- dug beneath the mound and carried its earth away, so that it kept sinking;\n- broke the rams with falling beams;\n- prepared for the wall to fall. Behind it they {crescent}\n\nIn the end the attackers gave up on assault and walled the town in. That is the measure of a good defence: it leaves the enemy only the slow road.'),
 ('Plan a multi-file scenario about the escape from Plataea.', 'Salve! Few escapes are finer. About two hundred and twenty men resolved to climb over the besiegers\' own wall. {bricks} Then {storm}\n\n**The ground**\n- A small town in the centre, ringed by its own wall, a ditch, and the besiegers\' wall with towers.\n- Open country beyond, with a road to Athens.\n\n**The story**\n1. *Counting the bricks:* bring a scout close to the enemy wall, unseen, to learn its height.\n2. *Building the ladders:* gather wood before the food runs out.\n3. *The storm:* the attempt opens, and a small party must take two towers quietly.\n4. *The crossing:* hold the gap while the rest pass, then reach the road.\n\n**The files**\n- `build.py` makes the map, the units and the triggers.\n- `plataea.xs` counts the food, the wood, and the men who escape.\n- `Besiegers.per` keeps the guards at their posts until the alarm is raised.\n\n**How they connect:** the build script attaches the other two. The triggers call XS functions by name, and the alarm reaches the AI through a signal. I check each of those links before handing you the result.\n\nShall I begin with the ground, or would you like to change the story first?'),
 ('Write XS that makes a besieged player slowly run out of food.', 'Hunger, the oldest siege engine. Vercingetorix knew it at Alesia, where {corn}\n\n' + HUNGER + '\n\nThe town eats 2 food each second, so 600 food lasts five minutes. Call `beginSiegeHunger()` from a script-call effect when the ring closes, and `endSiegeHunger()` when relief arrives.\n\nThe script only empties the store. Add a trigger that watches for player 2 having no food, and let it bring the surrender. Test the pace in the game, since villagers still gathering will slow it.'),
 ('Create a random map where every player starts inside stone walls. Definitive Edition.', 'Ad moenia, to the walls! Each player begins in a walled town with four towers. The richer gold lies outside, so sooner or later someone must open a gate.\n\n' + WALLED + '\n\n**Three things to know**\n- The town center is placed before the wall. Otherwise the wall forms around the middle of the map.\n- The two wall distances are equal, for a varying radius may leave gaps beside the gates.\n- Forests keep 23 tiles away from the start, so they do not swallow the wall at 18.\n\nThis has passed a structure check only. Generate it several times in the editor and walk the whole ring, looking for gaps.'),
 ('My AI attacks walls with swordsmen. How do I make it build rams?', 'Give it the right tool:\n' + RAMS + '\nThis keeps up to four rams, counting those in training. `can-train` already checks the age, the building and the cost, but the AI must have built a Siege Workshop.\n\nA rule elsewhere must send them into the attack.'),
 ('Did the Romans use trebuchets?', 'Not the great counterweight trebuchet of the game. That belongs to the Middle Ages. In my tenth book I describe the engines of my own day: scorpiones, catapults and ballistae, driven by twisted cords, with rams, towers and tortoises to work at the wall.\n\nFor a Roman scenario, use rams, siege towers and scorpions, and leave the trebuchet at home.'),
]
