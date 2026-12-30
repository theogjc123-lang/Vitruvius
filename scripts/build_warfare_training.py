"""Build training/erudition_v1.jsonl, training/sieges_v1.jsonl and knowledge/warfare/passages.csv.
Usage: python scripts/build_warfare_training.py [FOLDER_OF_SOURCE_TEXTS]
Quotations live once, in PASSAGES. Exercises name them as {id}, so a quotation cannot drift.
Given the folder of source texts, every quotation is first checked word for word against its book.
"""
import csv, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'scripts'))
import siege_lessons
BOOKS = {  # key: author, work, translator, Project Gutenberg number
    'suntzu': ('Sun Tzu', 'The Art of War', 'Lionel Giles', 66706),
    'caesar': ('Caesar', 'Gallic War', 'W. A. MacDevitt', 10657),
    'vitruvius': ('Vitruvius', 'Ten Books on Architecture', 'M. H. Morgan', 20239),
    'polybius1': ('Polybius', 'Histories', 'E. S. Shuckburgh', 44125),
    'polybius2': ('Polybius', 'Histories', 'E. S. Shuckburgh', 44126),
    'thucydides': ('Thucydides', 'Peloponnesian War', 'Richard Crawley', 7142)}
PASSAGES = {  # id: book, place, words, lesson
    'uphill': ('suntzu', '7.33', 'It is a military axiom not to advance uphill against the enemy, nor to oppose him when he comes downhill.', 'Do not fight a slope as well as an army.'),
    'highground': ('suntzu', '9.11', 'All armies prefer high ground to low,', 'High ground is worth holding before any battle.'),
    'midstream': ('suntzu', '9.4', 'It will be best to let half the army get across, and then deliver your attack.', 'Strike a river crossing while it is divided.'),
    'birds': ('suntzu', '9.22', 'The rising of birds in their flight is the sign of an ambuscade.', 'Ground gives warning to those who watch it.'),
    'heights': ('suntzu', '10.10', 'if you are beforehand with your adversary, you should occupy the raised and sunny spots, and there wait for him to come up.', 'Take the height first, then wait.'),
    'halfway': ('suntzu', '10.29', 'but are unaware that the nature of the ground makes fighting impracticable, we have still gone only halfway towards victory.', 'Knowing both armies is not enough without knowing the ground.'),
    'javelins': ('caesar', '1.25', "His soldiers, hurling their javelins from the higher ground, easily broke the enemy's phalanx.", 'Height favours missiles against a dense formation.'),
    'hedges': ('caesar', '2.17', 'had made these hedges present a fortification like a wall, through which it was not only impossible to enter, but even to penetrate with the eye.', 'Hedges stop both movement and sight.'),
    'nervii': ('caesar', '2.19', 'the Nervii ran down to the river with such incredible speed that they seemed to be in the woods, the river, and close upon us almost at the same time.', 'Woods hide an army; a slope gives it speed.'),
    'valley': ('caesar', '5.32', 'when the greater part of the line of march had descended into a considerable valley, they suddenly presented themselves on either side of that valley,', 'A column in a valley can be struck from both sides.'),
    'marsh': ('caesar', '7.19', 'they would overpower them from the higher ground while sticking in it,', 'A marsh below a hill multiplies the strength of the hill.'),
    'gergovia': ('caesar', '7.52', 'he had given up a certain victory, lest even a trifling loss should occur in the contest owing to the disadvantage of position.', 'A wise commander refuses bad ground, even when he might win.'),
    'alesia': ('caesar', '7.85', 'The least elevation of ground, added to a declivity, exercises a momentous influence.', 'Even a small slope matters.'),
    'mist': ('polybius1', '3.84', 'the mist was so thick, and the enemy were charging down from the upper ground at so many points at once,', 'Height, surprise and poor sight work together.'),
    'defile': ('polybius1', '3.83', 'a low valley enclosed on both sides by long lines of lofty hills.', 'Trasimene: a valley shut at both ends is a trap.'),
    'phalanx': ('polybius2', '18.31', 'it is indispensable to have a country flat, bare, and without such impediments as ditches, cavities, depressions, steep banks, or beds of rivers:', 'The phalanx needs perfect ground; rough ground breaks it.'),
    'dyke': ('polybius2', '11.16', 'as they ascended the opposite bank they found the enemy above them.', 'A ditch disorders attackers and leaves them below the defender.'),
    'thicket': ('thucydides', '4.29', 'the smaller number who knew the country would, he thought, have the advantage over the larger who were ignorant of it,', 'In woods, knowledge of the ground can outweigh numbers.'),
    'fire': ('thucydides', '4.30', 'Demosthenes was now able for the first time to see how numerous the Lacedaemonians really were,', 'When the wood burned, the hidden army was revealed.'),
    'towers': ('vitruvius', '1.5.2', 'The towers must be projected beyond the line of wall, so that an enemy wishing to approach the wall to carry it by assault may be exposed to the fire of missiles on his open flank from the towers on his right and left.', 'Towers should cover each other and the wall.'),
    'bowshot': ('vitruvius', '1.5.4', 'The towers should be set at intervals of not more than a bowshot apart,', 'Space towers by the range of the weapon.'),
    'site': ('vitruvius', '1.4.1', 'Such a site will be high, neither misty nor frosty, and in a climate neither hot nor cold, but temperate; further, without marshes in the neighbourhood.', 'Choose high, dry, healthy ground.'),
}
HILL = '''```rms
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 30
  base_size 9
  circle_radius 38
}
/* The prize: one raised land in the centre, on ground of its own. */
create_land {
  terrain_type DIRT
  land_position 50 50
  base_size 6
  number_of_tiles 160
  base_elevation 4
}

<ELEVATION_GENERATION>

<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 8
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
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
  min_distance_to_players 8
  max_distance_to_players 9
}
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 13
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 18
}
/* Extra gold only on the hill, found by its terrain. */
create_object GOLD {
  number_of_objects 5
  number_of_groups 2
  set_tight_grouping
  set_gaia_object_only
  terrain_to_place_on DIRT
}
```'''
XS = '''```xs
// Player 1 deals half as much damage again from higher ground, instead of a quarter.
void giveHillMastery() {
    xsSetPlayerAttribute(1, cAttributeElevationBonusHigher, 0.25);
}
```'''
EXERCISES = [  # question, answer
 ('How does elevation affect combat in Age of Empires II: Definitive Edition?', 'A unit striking from higher ground deals 1.25 times its damage. Striking upward, it deals only 0.75 times. So where a blow on the level deals 8, it deals 10 downhill and 6 uphill.\n\nTwo civilizations bend the rule:\n- **Tatars** deal a further 25% from higher ground, so 1.5 times in all.\n- **Georgians** take 15% less damage while they stand on the higher ground.\n\nCaesar would nod at this. At Alesia he wrote: {alesia}'),
 ('Two equal armies meet on a slope in AoE2 DE. How much does the hill matter?', 'A great deal. The upper army deals 1.25 times its damage and the lower only 0.75, so blow for blow the hill gives an advantage of five to three.\n\nSun Tzu reached the same counsel without a calculator: {uphill}\n\nIf you hold the bottom, do not trade blows there. Draw them down, go around, or fight elsewhere.'),
 ('Who has the best hill bonus in AoE2 DE?', 'For attack, the Tatars: 1.5 times damage from higher ground, where others have 1.25. For defence, the Georgians: they take 15% less damage while on the higher ground.'),
 ('What did Caesar say about high ground?', 'Salve! He speaks of it as a man who paid for the lesson. Three moments from the *Gallic War*:\n\n- **Against the Helvetii (1.25):** {javelins}\n- **Before Avaricum (7.19):** he would not storm a hill ringed by marsh, because the Gauls meant to wait until the Romans were stuck: {marsh}\n- **At Alesia (7.85):** {alesia}\n\nThe thread through all three is that ground fights for whoever chose it first.'),
 ('What does Sun Tzu say about fighting on hills?', 'His rule is short: {uphill} Elsewhere he observes that {highground} and sunny places to dark ones.\n\nOn steep heights he adds that {heights}\n\nTake the hill before the battle, then let the enemy do the climbing.'),
 ('Did Sun Tzu say "Keep your friends close, and your enemies closer"?', 'It is often credited to him, but the line does not appear in Lionel Giles\'s translation of *The Art of War*. If you want a true line for your scenario, try this one, on the value of scouting: {birds}'),
 ('Is knowing yourself and the enemy enough, according to Sun Tzu?', 'Not quite. He asks for a third thing, the ground. A general may know that both armies are ready to fight, {halfway}\n\nIn the game the lesson is the same: scout the map as carefully as you scout your opponent.'),
 ('Why did the Macedonian phalanx lose to the Roman legion?', 'Polybius, who studied both, blames the ground more than the men. Face to face on a level field he thought the phalanx irresistible, but to use it, {phalanx}\n\nSuch fields are rare, and an enemy may simply decline to fight there. The legion could fight in smaller bodies, on broken ground, and strike where the phalanx had come apart.\n\nA scenario can teach this well: give the phalanx an open plain, then make the objective lie beyond a stream and a ditch.'),
 ('Tell me about the ambush at Lake Trasimene and how terrain made it work.', 'In 217 BC Hannibal chose his ground first and let the Romans walk into it. Polybius describes {defile} A hill closed the front. At the rear, only a narrow path ran between the cliff and the lake.\n\nHe hid his troops behind the hills by night. In the morning {mist} that the officers could not tell what was happening.\n\nFour things worked together: height, concealment, a closed exit and poor sight. Remove any one, and Flaminius might have lived.'),
 ('Design an AoE2 scenario based on Lake Trasimene. Just the plan for now.', 'Salve! A cruel lesson, but a fine stage. Here is the plan.\n\n**The ground**\n- A long, low valley, with raised ground on both sides.\n- Water along one edge, a steep hill at the far end, and a narrow way in behind.\n- Woods on the slopes, to hide what waits there.\n\n**The players**\n- Player 1: Flaminius and his column, marching in line.\n- Player 2: Hannibal, in three groups: slingers on one slope, Gauls and cavalry on the other, veterans at the far end.\n\n**The events**\n1. The column enters the valley. An area condition near the middle watches for it.\n2. Hannibal\'s groups attack from every side at once.\n3. Cavalry closes the entrance.\n4. The Romans win by bringing a set number of men out alive, not by killing everyone.\n\n**The files:** a Python build script for the map and triggers, an XS file only if we want scoring, and an AI file that keeps Hannibal\'s men still until the signal.\n\nThe hill bonus will help Hannibal by itself, so test the numbers before adding more of his troops. Shall I start with the ground?'),
 ('How did forests affect ancient battles?', 'They hid armies and broke up formations. Two witnesses:\n\n- **Caesar at the Sambre (2.19):** warriors waited unseen in a wood above the river, then charged. {nervii}\n- **Thucydides on Sphacteria (4.29):** Demosthenes feared to fight in the island\'s thickets, for {thicket}\n\nThen a careless fire burned the wood away, and {fire} The trees had been worth a good part of an army.'),
 ('Are forests in AoE2 like forests in real warfare?', 'Only partly. In the game a thick wood is a wall: units cannot march through the trees until they are cut. In life a wood was closer to a curtain. Men could pass through it slowly and out of order, and it hid them.\n\nSo to imitate a real forest ambush, do not fill the wood solidly. Leave clearings and gaps wide enough for troops, and put the ambushers there.'),
 ('How do rivers matter in battle, in history and on a map?', 'A river divides an army in two while it crosses. Sun Tzu advises: {midstream}\n\nOn a map, water makes the few crossings precious. Place shallows where you want battles to happen: one crossing gives a siege, two give a choice, and many make the river mere decoration.\n\nRaise the ground a little behind a crossing and its defender gains the hill bonus too. Use that with care, for it can be too strong.'),
 ('Why did Caesar refuse to attack the hill near Avaricum?', 'Because the ground was a trap with a brave face. The Gauls held a gentle hill almost surrounded by a marsh, and planned that {marsh}\n\nHis soldiers begged for the signal. He refused, and told them their lives mattered more to him than his own safety. Later, after his men overreached at Gergovia, he reminded them that at Avaricum {gergovia}\n\nCourage is common. Declining a bad field is rarer.'),
 ('What happened at Gergovia, and what does it teach a map maker?', 'Gergovia stood on a height. In 52 BC Caesar\'s men took the camps on the slope, then pressed on to the town wall without orders. They were driven down again with the loss of forty-six centurions and nearly seven hundred men.\n\nFor a map maker, it shows how a hill should tempt:\n- Put something worth having halfway up, not only at the top.\n- Make the climb easy to begin and hard to finish.\n- Leave level ground below, where a beaten army can recover. The tenth legion, on ground a little more level, checked the pursuit there.'),
 ('How can a ditch win a battle?', 'By spoiling order at the worst moment. At Mantinea, Philopoemen drew up his phalanx behind a dyke. The Spartans charged through it, lost their ranks, and {dyke}\n\nPolybius insists this was no accident: the general had chosen the spot for that purpose. A small obstacle in front of a ready line is worth many soldiers.'),
 ('Vitruvius, how should I place towers along a wall?', 'Ah, you ask me about my own trade. I set it down in my first book: {towers}\n\nAs for spacing: {bowshot} so that each tower can help its neighbours.\n\nThe same reasoning serves in the game. Set each tower where at least one other can reach the ground before it, and prefer the higher ground.'),
 ('Vitruvius, what makes a good site for a fortified town?', 'Health first, then defence. In my first book I wrote: {site}\n\nHigh ground gives you clean air, a long view, and an enemy who arrives out of breath. Then ask what Alexander asked his architect: can the fields nearby feed the city? A fortress without grain is a handsome prison.\n\nOn a map, that means wood, food and gold within reach of the hill, not merely the hill.'),
 ('Make me a map where everyone fights over one hill in the middle. Definitive Edition.', 'Salve! Then let the ground itself pick the quarrel. One raised land stands at the centre, with extra gold on top, and whoever holds it strikes downward at 1.25 times damage.\n\n' + HILL + '\n\n**How it works:** `base_elevation 4` raises the central land, and the slope forms around it. The section `<ELEVATION_GENERATION>` must be present, even though it is empty. The hill has a terrain of its own, `DIRT`, so the extra gold can find it.\n\nThis has passed a structure check only. Generate it in the scenario editor, and look at the slope before you invite your legions up it.'),
 ('Write XS that gives player 1 a stronger bonus from high ground.', 'A gift fit for a hill tribe. The game keeps this bonus in a player attribute, and the Tatars use the same value:\n\n' + XS + '\n\nEveryone already deals 1.25 times damage from higher ground. This adds 0.25, for 1.5 in all. Call `giveHillMastery()` from a script-call effect at the start of the scenario.\n\nThe call replaces the present value, so it adds nothing for a Tatar player, who already has 0.25.'),
 ('My AI ignores hills when it places towers in DE. What should I change?', 'Set `sn-ignore-tower-elevation` to 1, strange as that sounds:\n```per\n(defrule\n\t(true)\n=>\n\t(set-strategic-number sn-ignore-tower-elevation 1)\n\t(disable-self)\n)\n```\nBy its name, 0 should make the AI seek height, and that is how it worked in UserPatch. A bug report from January 2022 says the meaning is reversed in DE. It may have been corrected since, so try both values and watch where the towers rise.'),
 ('Which generals won by using the ground, and what can I borrow for scenarios?', 'Four to begin with, each with a stage ready made:\n\n1. **Hannibal at Trasimene:** a closed valley. Borrow the ambush.\n2. **Ambiorix against Sabinus and Cotta:** {valley} Borrow the retreat that goes wrong.\n3. **Philopoemen at Mantinea:** a dyke before the battle line. Borrow the small obstacle that decides everything.\n4. **Caesar at Alesia:** a hill town ringed by Roman works, with an army outside as well as in. Borrow the siege with two fronts.\n\nTell me which one calls to you, and I shall draw the ground.'),
 ('How were hedges used in war in Caesar\'s time?', 'As living walls. The Nervii had little cavalry, so they bent young trees and wove briars between them to stop the horsemen of their neighbours. Caesar says that they {hedges}\n\nIn the battle that followed, those hedges also hid one part of the Roman line from another, so that no one man could give all the orders. Dense growth hinders the eye as much as the foot.'),
 ('What does real high ground do that AoE2 leaves out?', 'The game makes height a multiplier: 1.25 times damage downward, 0.75 upward. Real slopes did more:\n\n- **Fatigue:** the climber arrives tired.\n- **Sight:** the man above sees more. At Alesia, Caesar chose a spot from which he could watch every quarter and send help.\n- **Speed:** a charge gathers pace downhill, as the Nervii showed.\n- **Order:** a slope pulls a dense formation apart.\n\nYou can suggest these with design. Put a watch post on the summit, place woods or a stream on the approach, and give the defender time to arrive first.'),
]

assert not PASSAGES.keys() & siege_lessons.PASSAGES.keys()
PASSAGES |= siege_lessons.PASSAGES


def quote(pid):
    return f'"{PASSAGES[pid][2].rstrip(",:;")}"'


def check_quotations(texts):
    for pid, (book, place, words, _) in PASSAGES.items():
        if re.sub(r'\s+', ' ', words) not in re.sub(r'\s+', ' ', (Path(texts) / f'{book}.txt').read_text(encoding='utf-8')): sys.exit(f'not in the source: {pid}')
    print(len(PASSAGES), 'quotations match their sources word for word')


def build(exercises):
    rows = []
    for q, a in exercises:
        cited = []
        def put(m):
            if m[1] not in PASSAGES: return m[0]
            cited.append(m[1]); q = quote(m[1])
            ends_sentence = re.match(r'\n|$| [A-Z]', m.string[m.end():])
            return q[:-1] + '."' if ends_sentence and q[-2] not in '.!?' else q
        a = re.sub(r'\{(\w+)\}', put, a)
        a = re.sub(r'\[\[(\w+)>(\w+)\]\]', lambda m: str(siege_lessons.blows(m[1], m[2])), a)
        if cited:
            seen = dict.fromkeys((PASSAGES[c][0], PASSAGES[c][1]) for c in cited)
            a += '\n\nSources: ' + '; '.join(f'{BOOKS[b][0]}, *{BOOKS[b][1]}* {p} (tr. {BOOKS[b][2]})' for b, p in seen) + '.'
        rows.append((q, a))
    return rows


if __name__ == '__main__':
    if len(sys.argv) > 1: check_quotations(sys.argv[1])
    for name, exercises in (('erudition_v1', EXERCISES), ('sieges_v1', siege_lessons.EXERCISES)):
        rows = build(exercises)
        with open(ROOT / f'training/{name}.jsonl', 'w', encoding='utf-8') as f:
            for q, a in rows: f.write(json.dumps({'contents': [{'role': 'user', 'parts': [{'text': q}]}, {'role': 'model', 'parts': [{'text': a}]}]}, ensure_ascii=False) + '\n')
        print(len(rows), 'exercises in', name)
    with open(ROOT / 'knowledge/warfare/passages.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(['id', 'author', 'work', 'place', 'translator', 'gutenberg_ebook', 'quotation', 'lesson'])
        for pid, (b, p, words, lesson) in PASSAGES.items(): w.writerow([pid, *BOOKS[b][:2], p, *BOOKS[b][2:], words, lesson])
